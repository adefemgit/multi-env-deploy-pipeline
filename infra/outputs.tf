output "public_ip" {
  description = "Server public IP"
  value       = aws_instance.web.public_ip
}

output "ssh_personal" {
  description = "Log in as yourself"
  value       = "ssh -i ~/.ssh/github ubuntu@${aws_instance.web.public_ip}"
}

output "ssh_deploy" {
  description = "Test the GitHub Actions deploy key"
  value       = "ssh -i ~/.ssh/github_deploy deploy@${aws_instance.web.public_ip}"
}

output "staging_url" {
  value = "http://${aws_instance.web.public_ip}:8082"
}

output "production_url" {
  value = "http://${aws_instance.web.public_ip}"
}
