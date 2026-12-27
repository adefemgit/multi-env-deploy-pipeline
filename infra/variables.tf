variable "aws_region" {
  description = "region to deploy to"
  type        = string
  default     = "eu-north-1"

}

variable "project_name" {
  type    = string
  default = "multi-env-deploy"

}

variable "instance_type" {
  type    = string
  default = "t3.micro"
}

variable "public_key_path" {
  type    = string
  default = "~/.ssh/github.pub"
}

variable "deploy_public_key_path" {
  description = "Path to the GitHub Actions deploy public key"
  type        = string
  default     = "~/.ssh/github_deploy.pub"
}
